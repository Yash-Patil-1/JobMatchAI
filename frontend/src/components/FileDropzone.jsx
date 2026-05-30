import { useCallback } from 'react'
import { useDropzone } from 'react-dropzone'
import { Upload, FileText, CheckCircle, Loader2 } from 'lucide-react'

export default function FileDropzone({ onFileAccepted, isLoading = false, uploadedFile = null }) {
  const onDrop = useCallback((acceptedFiles) => {
    if (acceptedFiles.length > 0) {
      onFileAccepted(acceptedFiles[0])
    }
  }, [onFileAccepted])

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: {
      'application/pdf': ['.pdf'],
      'application/vnd.openxmlformats-officedocument.wordprocessingml.document': ['.docx'],
    },
    maxSize: 5 * 1024 * 1024,
    multiple: false,
  })

  if (isLoading) {
    return (
      <div className="card flex flex-col items-center justify-center gap-4 border-brand-blue/30">
        <Loader2 className="w-8 h-8 text-brand-blue animate-spin" />
        <p className="text-frost text-body-sm">Parsing resume...</p>
        <p className="text-caption text-ash">Extracting skills, experience, education</p>
      </div>
    )
  }

  if (uploadedFile) {
    return (
      <div className="card flex flex-col items-center justify-center gap-3 border-accent-green/30">
        <CheckCircle className="w-8 h-8 text-accent-green" />
        <p className="text-frost text-body-sm font-medium">{uploadedFile.filename}</p>
        <p className="text-caption text-fog">
          {uploadedFile.skills?.length || 0} skills detected
        </p>
        <button
          onClick={() => onFileAccepted(null)}
          className="text-caption text-ash hover:text-frost underline underline-offset-2"
        >
          Upload different file
        </button>
      </div>
    )
  }

  return (
    <div
      {...getRootProps()}
      className={`card flex flex-col items-center justify-center gap-4 cursor-pointer
        border-dashed transition-colors duration-200
        ${isDragActive ? 'border-brand-blue' : 'hover:border-smoke'}`}
    >
      <input {...getInputProps()} />
      <Upload className={`w-8 h-8 ${isDragActive ? 'text-brand-blue' : 'text-ash'}`} />
      <div className="text-center">
        <p className="text-frost text-body-sm">
          {isDragActive ? 'Drop here' : 'Drag & drop your resume'}
        </p>
        <p className="text-caption text-ash mt-1">PDF or DOCX · Max 5MB</p>
      </div>
    </div>
  )
}
